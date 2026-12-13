---
type: "Dataset"
title: "Carreteras principales de Bolivia (2002)"
description: "Información geoespacial de las principales carreteras del territorio boliviano, su origen y destino de los mismos y muestra las vías troncales de transitabilidad, siendo un rol preponderante en el crecimiento económico de Bolivia por constituir un factor crítico para el desarrollo de los sectores p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/metadata.json"
    title: "Metadatos de geonode:carreterasprincipales_5a9b532c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carreteras principales de Bolivia (2002)"
    alt_label:
      - "geonode:carreterasprincipales_5a9b532c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 297024
      sha256: "a25304c55fec10e62b78cfd6754c324b1ba4d02df60f435799a0863e75164175"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 661522
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123545
      sha256: "a0efff02989232e7ed35e9e8260e41b8017182332846136c6d98d317416c5b4d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.513615, -22.895204, -57.71413, -10.387411]
---

# Carreteras principales de Bolivia (2002)

Información geoespacial de las principales carreteras del territorio boliviano, su origen y destino de los mismos y muestra las vías troncales de transitabilidad, siendo un rol preponderante en el crecimiento económico de Bolivia por constituir un factor crítico para el desarrollo de los sectores productivos, en especial los de agricultura e industria. Así mismo por constituir un medio incuestionable para el desarrollo de la integración física entre los países de la subregión. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:carreterasprincipales_5a9b532c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 395
- **Extensión WGS84:** `[-69.513615, -22.895204, -57.71413, -10.387411]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carreterasprincipales_5a9b532c`).
[^metadata]: Metadatos de geonode:carreterasprincipales_5a9b532c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carreterasprincipales_5a9b532c/datapackage.json`).
