---
type: "Dataset"
title: "Localización de Aeropuertos AASANA, Bolivia (2018)"
description: "Información geoespacial de la localización de los principales aeropuertos internacionales y nacionales que están en el territorio nacional, los mismos ocupan una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizada de la Administraci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/metadata.json"
    title: "Metadatos de geonode:aeropuertos_2018_2b0befc9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Aeropuertos AASANA, Bolivia (2018)"
    alt_label:
      - "geonode:aeropuertos_2018_2b0befc9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6121
      sha256: "59825088356fa34a4f2db1b54d9e398d13f965b2386fb2ce0d7c2955c6f83920"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13503
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23723
      sha256: "774325c83fbaf440fa5f7b9edd71a382e0ae93364d22b665cc0cf0feeed57e15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.429569, -22.770556, -57.823889, -10.888889]
---

# Localización de Aeropuertos AASANA, Bolivia (2018)

Información geoespacial de la localización de los principales aeropuertos internacionales y nacionales que están en el territorio nacional, los mismos ocupan una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizada de la Administración de Aeropuertos y Servicios Auxiliares a la Navegación Aérea (AASANA), actualizado a junio 2018.

## Ficha técnica

- **Capa original:** `geonode:aeropuertos_2018_2b0befc9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-69.429569, -22.770556, -57.823889, -10.888889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_2018_2b0befc9`).
[^metadata]: Metadatos de geonode:aeropuertos_2018_2b0befc9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_2018_2b0befc9/datapackage.json`).
