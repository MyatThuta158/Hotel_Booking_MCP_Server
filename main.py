from mcp.server.mcpserver import MCPServer
import pyodbc


# Create MCP Server
mcp = MCPServer("Hotel Booking MCP Server")


# MSSQL connection
def get_connection():
    return pyodbc.connect(
        "Driver={ODBC Driver 17 for SQL Server};"
        "Server=localhost;"
        "Database=HotelBookingSystem;"
        "Trusted_Connection=yes;"
    )


# =====================================================
# Get All Customers
# =====================================================

@mcp.tool()
def get_all_customers() -> list:
    """
    Fetch all customers from Customers table
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            CustomerID,
            FirstName,
            LastName,
            Email,
            PhoneNumber,
            City,
            Country
        FROM Customers
    """)

    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "CustomerID": row.CustomerID,
            "Name": f"{row.FirstName} {row.LastName}",
            "Email": row.Email,
            "Phone": row.PhoneNumber,
            "City": row.City,
            "Country": row.Country
        }
        for row in rows
    ]



# =====================================================
# Get All Rooms
# =====================================================

@mcp.tool()
def get_all_rooms() -> list:
    """
    Fetch all rooms
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            RoomID,
            RoomNumber,
            RoomType,
            Floor,
            Capacity,
            PricePerNight,
            Status
        FROM Rooms
    """)

    rows = cursor.fetchall()

    conn.close()


    return [
        {
            "RoomID": row.RoomID,
            "RoomNumber": row.RoomNumber,
            "RoomType": row.RoomType,
            "Floor": row.Floor,
            "Capacity": row.Capacity,
            "Price": float(row.PricePerNight),
            "Status": row.Status
        }
        for row in rows
    ]



# =====================================================
# Get Available Rooms
# =====================================================

@mcp.tool()
def get_available_rooms() -> list:
    """
    Get rooms where status is Available
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            RoomNumber,
            RoomType,
            Capacity,
            PricePerNight,
            Amenities
        FROM Rooms
        WHERE Status='Available'
    """)

    rows = cursor.fetchall()

    conn.close()


    return [
        {
            "RoomNumber": row.RoomNumber,
            "RoomType": row.RoomType,
            "Capacity": row.Capacity,
            "Price": float(row.PricePerNight),
            "Amenities": row.Amenities
        }
        for row in rows
    ]



# =====================================================
# Get All Bookings
# =====================================================

@mcp.tool()
def get_all_bookings() -> list:
    """
    Fetch all bookings with customer and room information
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            b.BookingID,
            c.FirstName,
            c.LastName,
            r.RoomNumber,
            r.RoomType,
            b.CheckInDate,
            b.CheckOutDate,
            b.TotalPrice,
            b.BookingStatus,
            b.PaymentStatus

        FROM Bookings b

        INNER JOIN Customers c
            ON b.CustomerID=c.CustomerID

        INNER JOIN Rooms r
            ON b.RoomID=r.RoomID

    """)

    rows = cursor.fetchall()

    conn.close()


    return [
        {
            "BookingID": row.BookingID,
            "Customer": f"{row.FirstName} {row.LastName}",
            "Room": row.RoomNumber,
            "RoomType": row.RoomType,
            "CheckIn": str(row.CheckInDate),
            "CheckOut": str(row.CheckOutDate),
            "TotalPrice": float(row.TotalPrice),
            "BookingStatus": row.BookingStatus,
            "PaymentStatus": row.PaymentStatus
        }
        for row in rows
    ]



# =====================================================
# Get Active Bookings
# =====================================================

@mcp.tool()
def get_active_bookings() -> list:
    """
    Get confirmed and pending bookings
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            b.BookingID,
            c.FirstName,
            c.LastName,
            r.RoomNumber,
            b.CheckInDate,
            b.CheckOutDate

        FROM Bookings b

        JOIN Customers c
        ON b.CustomerID=c.CustomerID

        JOIN Rooms r
        ON b.RoomID=r.RoomID

        WHERE b.BookingStatus IN
        ('Confirmed','Pending')

    """)

    rows = cursor.fetchall()

    conn.close()


    return [
        {
            "BookingID": row.BookingID,
            "Customer": f"{row.FirstName} {row.LastName}",
            "Room": row.RoomNumber,
            "CheckIn": str(row.CheckInDate),
            "CheckOut": str(row.CheckOutDate)
        }
        for row in rows
    ]



# Run MCP server

if __name__ == "__main__":
    mcp.run()