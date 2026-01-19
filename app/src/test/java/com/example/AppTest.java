package com.example;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNotNull;

import org.junit.Test;

/**
 * Unit test for simple App.
 */
public class AppTest {

    @Test
    public void testApp() {
        App app = new App();
        assertNotNull("App should not be null", app);
    }

    @Test
    public void testGetGreeting() {
        App app = new App();
        String greeting = app.getGreeting();
        assertNotNull("Greeting should not be null", greeting);
        assertEquals("Hello from Nexus Demo App!", greeting);
    }
}
