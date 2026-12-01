/*
The MIT License (MIT)
Copyright (c) 2015 Alex Gyori
Copyright (c) 2022 Kaiyao Ke
Copyright (c) 2015 Owolabi Legunsen
Copyright (c) 2015 Darko Marinov
Copyright (c) 2015 August Shi


Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
*/


package edu.illinois.nondex.instr.registry;

import java.io.PrintStream;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;

/**
 * Command-line entry point for registry composition outside Maven.
 *
 * <p>Usage: {@code ComposeMain <registry.json> <stock nondex-instr.jar> <output root> [candidate,...]}.
 * The composed directory path is written to standard output.
 */
public final class ComposeMain {

    private ComposeMain() {
    }

    /**
     * Composes a registry with an existing stock instrumentation JAR.
     *
     * @param args registry, stock JAR, output root, and optional comma-separated candidates
     * @throws Exception if composition fails
     */
    public static void main(String... args) throws Exception {
        if (args.length < 3 || args.length > 4) {
            throw new IllegalArgumentException(
                    "usage: ComposeMain <registry.json> <stock-jar> <output-root> [candidate,...]");
        }
        List<String> candidates = args.length == 4 ? RegistryComposer.candidates(args[3]) : new ArrayList<String>();
        Path out = RegistryComposer.compose(Paths.get(args[0]), candidates, Paths.get(args[1]), Paths.get(args[2]));
        PrintStream stdout = System.out;
        stdout.println(out.toAbsolutePath());
    }
}
