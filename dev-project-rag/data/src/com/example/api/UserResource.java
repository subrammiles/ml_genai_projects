package com.example.api;

import javax.ws.rs.*;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;

@Path("/users")
@Produces(MediaType.APPLICATION_JSON)
public class UserResource {

    @GET
    public Response getAllUsers() {
        return Response.ok("List of users").build();
    }

    @GET
    @Path("/{id}")
    public Response getUserById(@PathParam("id") String id) {
        return Response.ok("User with id: " + id).build();
    }

    @POST
    @Consumes(MediaType.APPLICATION_JSON)
    public Response createUser(String user) {
        return Response.status(201).entity("User created").build();
    }
}
