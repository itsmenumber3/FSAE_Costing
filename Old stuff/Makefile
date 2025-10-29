CC = gcc
CFLAGS = -Wall -Wextra -std=c99
LDFLAGS = -lpthread

SOURCES = main.c civetweb/civetweb.c
OBJECTS = $(SOURCES:.c=.o)
EXECUTABLE = web_server

all: $(EXECUTABLE)

$(EXECUTABLE): $(OBJECTS)
	$(CC) $(OBJECTS) -o $@ $(LDFLAGS)

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@

clean:
	rm -f $(OBJECTS) $(EXECUTABLE)

.PHONY: all clean