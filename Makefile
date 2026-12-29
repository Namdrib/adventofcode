# Makefile for adventofcode

CFLAGS = -std=gnu++11 -O2 -Wall
JFLAGS = -Xlint

%.bin: %.cpp
	g++ -o $@ $^ $(CFLAGS)

# Keep checked builds separate from the normal day binaries.
src/test/%.bin: src/main/%.cpp src/main/util/helpers.cpp
	g++ -o $@ $< $(CFLAGS) -D_GLIBCXX_ASSERTIONS

%.class: %.java
	javac $^ $(JFLAGS)

%.exe: %.cs
	mcs /out:$@ $^

clean:
	find ./ -type f \( -iname a -o -iname \*.class -o -iname \*.exe -o -name \*.bin \) -print0 -delete

# Run tests like this:
# compile
# a="src/main/_2020/day01.bin"

# run main input
# make "$a" && time ./$a < $(echo "${a%*.*}_00.in" | sed 's/main/test/')

