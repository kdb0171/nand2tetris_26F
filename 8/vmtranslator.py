'''
N2T Projects 7 & 8 Virtual Machine, VM Translater
stough F26

'''


from vm_codewriter import CodeWriter
from vm_parser import (CommandType,
                       Parser)
import os
import sys


def translate_file(parser, coder):
    '''Translate every command from one parsed .vm file.'''
    while parser.hasMoreLines():
        parser.advance()
        ctype = parser.commandType()
        coder.writeComment(parser.curLine())

        if ctype == CommandType.C_ARITMETIC:
            coder.writeArithmetic(parser.arg1())
        elif ctype in (CommandType.C_PUSH, CommandType.C_POP):
            coder.writePushPop(ctype, parser.arg1(), parser.arg2())
        elif ctype == CommandType.C_LABEL:
            coder.writeLabel(parser.arg1())
        elif ctype == CommandType.C_GOTO:
            coder.writeGoto(parser.arg1())
        elif ctype == CommandType.C_IF:
            coder.writeIf(parser.arg1())
        elif ctype == CommandType.C_FUNCTION:
            coder.writeFunction(parser.arg1(), parser.arg2())
        elif ctype == CommandType.C_CALL:
            coder.writeCall(parser.arg1(), parser.arg2())
        elif ctype == CommandType.C_RETURN:
            coder.writeReturn()


def vm_translate(path, init=None):
    '''
    path: a .vm file or a directory containing .vm files.
    init: True/False to force/suppress the bootstrap code; None means
          "bootstrap only when translating a directory".
    '''
    path = os.path.normpath(path)

    if os.path.isdir(path):
        vm_files = sorted(os.path.join(path, f) for f in os.listdir(path)
                          if f.endswith('.vm'))
        outputfile = os.path.join(path, os.path.basename(path) + '.asm')
        if init is None:
            init = True
    else:
        vm_files = [path]
        outputfile = os.path.splitext(path)[0] + '.asm'
        if init is None:
            init = False

    if not vm_files:
        print(f'vmtranslator: no .vm files found in {path}.')
        return

    coder = CodeWriter(outputfile)
    if init:
        coder.writeInit()

    for vm_file in vm_files:
        coder.setFileName(vm_file)   # statics are named after each file
        translate_file(Parser(inputfile=vm_file), coder)

    coder.close()


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    flags = [a for a in sys.argv[1:] if a.startswith('--')]
    init = True if '--init' in flags else False if '--no-init' in flags else None
    vm_translate(args[0], init)