---
type: "Dataset"
title: "Mapa de carreteras principales de Bolivia, 2002"
description: "El presente mapa muestra las principales carreteras del territorio boliviano, su origen y destino de los mismos y muestra las vías troncales de transitabilidad, siendo un rol preponderante en el crecimiento económico de Bolivia por constituir un factor crítico para el desarrollo de los sectores pro…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/metadata.json"
    title: "Metadatos de geonode:carreterasprincipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de carreteras principales de Bolivia, 2002"
    alt_label:
      - "geonode:carreterasprincipales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 299548
      sha256: "75cd1af5d8cff23573c1cd826303c4f08db83989e8d18b1514021caa2f4891b2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 655705
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123545
      sha256: "a0efff02989232e7ed35e9e8260e41b8017182332846136c6d98d317416c5b4d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.513615, -22.895204, -57.71413, -10.387411]
---

# Mapa de carreteras principales de Bolivia, 2002

El presente mapa muestra las principales carreteras del territorio boliviano, su origen y destino de los mismos y muestra las vías troncales de transitabilidad, siendo un rol preponderante en el crecimiento económico de Bolivia por constituir un factor crítico para el desarrollo de los sectores productivos, en especial los de agricultura e industria. Así mismo por constituir un medio incuestionable para el desarrollo de la integración física entre los países de la subregión. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:carreterasprincipales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 395
- **Extensión WGS84:** `[-69.513615, -22.895204, -57.71413, -10.387411]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carreterasprincipales`).
[^metadata]: Metadatos de geonode:carreterasprincipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carreterasprincipales/datapackage.json`).
