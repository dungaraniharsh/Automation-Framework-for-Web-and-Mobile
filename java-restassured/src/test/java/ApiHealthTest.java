import io.restassured.RestAssured;
import org.junit.jupiter.api.Test;
import static org.hamcrest.Matchers.*;

public class ApiHealthTest {
    @Test
    public void healthCheck() {
        RestAssured.baseURI = "https://api.example.com";
        RestAssured.given()
            .when().get("/health")
            .then().statusCode(200)
            .and().body("status", equalTo("ok"));
    }
}
