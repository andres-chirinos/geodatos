---
type: "Dataset"
title: "Mapa solar de Bolivia_ 2010"
description: "El presente mapa muestra información basada en la implementación de técnicas de interpolación, a partir de Sistemas de Información Geográfica (SIG) e imágenes satelitales, aplicando la metodología SSE (Surface meteorology and Solar Energy)de la Nasa. obteniendo así con estos valores la distribución…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_solar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_solar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/metadata.json"
    title: "Metadatos de geonode:solar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa solar de Bolivia_ 2010"
    alt_label:
      - "geonode:solar"
      - "geodatosbolivia_presidencia_geobolivia_geonode_solar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_solar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 865794
      sha256: "69989d3b3629275d99cf07f9ab1e8bc28f4143fb3dc2b1bb9c63b081ca22e70a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_solar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1796820
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_solar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100177
      sha256: "bbe2eec58a83818aa78bdf520648b213c08d26adf8b2fdacbebd451bbb7675ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Mapa solar de Bolivia_ 2010

El presente mapa muestra información basada en la implementación de técnicas de interpolación, a partir de Sistemas de Información Geográfica (SIG) e imágenes satelitales, aplicando la metodología SSE (Surface meteorology and Solar Energy)de la Nasa. obteniendo así con estos valores la distribución temporal y espacial de la radiación solar. La presencia de la Cordillera de los Andes modifica en alguna medida la radiación solar, beneficiando con una mayor tasa a las zonas altas como el altiplano. Elaborado en el proyecto de Energía Solar de la Universidad Mayor de San Simón de Cochabamba difundido a través del Proyecto El Sol que ejecuta ENERGETICA y la windkraft Simonsfeld AG, en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:solar`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_solar`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_solar)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_solar) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_solar`).
[^metadata]: Metadatos de geonode:solar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_solar/datapackage.json`).
