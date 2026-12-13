---
type: "Dataset"
title: "Radiación Solar de Bolivia (2010)"
description: "Información geoespacial basada en la implementación de técnicas de interpolación, a partir de Sistemas de Información Geográfica (SIG) e imágenes satelitales, aplicando la metodología SSE (Surface meteorology and Solar Energy) de la Nasa. Obteniendo así con estos valores la distribución temporal y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/metadata.json"
    title: "Metadatos de geonode:solar_8ef362df en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radiación Solar de Bolivia (2010)"
    alt_label:
      - "geonode:solar_8ef362df"
      - "geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 773342
      sha256: "b9f9b66ec8cbe98e54c044eae3e0801c44ef288cb61d547ebe3e625cdd368691"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1797049
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100177
      sha256: "bbe2eec58a83818aa78bdf520648b213c08d26adf8b2fdacbebd451bbb7675ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Radiación Solar de Bolivia (2010)

Información geoespacial basada en la implementación de técnicas de interpolación, a partir de Sistemas de Información Geográfica (SIG) e imágenes satelitales, aplicando la metodología SSE (Surface meteorology and Solar Energy) de la Nasa. Obteniendo así con estos valores la distribución temporal y espacial de la radiación solar. La presencia de la Cordillera de los Andes modifica en alguna medida la radiación solar, beneficiando con una mayor tasa a las zonas altas como el altiplano. Elaborado en el proyecto de Energía Solar de la Universidad Mayor de San Simón de Cochabamba difundido a través del Proyecto El Sol que ejecuta ENERGETICA y la windkraft Simonsfeld AG, en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:solar_8ef362df`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_solar_8ef362df`).
[^metadata]: Metadatos de geonode:solar_8ef362df en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_solar_8ef362df/datapackage.json`).
