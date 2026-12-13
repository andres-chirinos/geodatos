---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia (2024)"
description: "Dato de las carreteras que conforman la RVF (Red Vial Fundamental) de la gestión 2024, lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/metadata.json"
    title: "Metadatos de geonode:abc_red_vial_fundamental_2024_3448ec20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia (2024)"
    alt_label:
      - "geonode:abc_red_vial_fundamental_2024_3448ec20"
      - "geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6871996
      sha256: "a821d0921b9c346b3c95b92e41b3977f6a42c02a653f0423c4c0536d12f80847"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16262162
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 441257
      sha256: "2c02f91c0f434373ed3585431b778bb8c279e096293b0117987e8d4b6c5de575"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594864, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia (2024)

Dato de las carreteras que conforman la RVF (Red Vial Fundamental) de la gestión 2024, lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decreto supremo 25134, los cuales no se los toma en cuenta. Una carretera o ruta es una vía de dominio y uso público, proyectada y construida fundamentalmente para la circulación de vehículos automóviles. Las carreteras se distinguen de un simple camino porque están especialmente concebidas para la circulación de vehículos de transporte.

## Ficha técnica

- **Capa original:** `geonode:abc_red_vial_fundamental_2024_3448ec20`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.594864, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_abc_red_vial_fundamental_2024_3448ec20`).
[^metadata]: Metadatos de geonode:abc_red_vial_fundamental_2024_3448ec20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_abc_red_vial_fundamental_2024_3448ec20/datapackage.json`).
