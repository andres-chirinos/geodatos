---
type: "Dataset"
title: "Mapa de vegetacion de Bolivia_ 2007"
description: "El mapa muestra los diferentes tipos de vegetación existentes en la región. Para su elaboración, se han interpretado y dibujado nuevamente los mosaicos de imágenes, los mapas topográficos y el modelo digital de elevación, para la totalidad del país. Se ha incorporado nueva información de campo, con…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vegetacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vegetacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/metadata.json"
    title: "Metadatos de geonode:vegetacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de vegetacion de Bolivia_ 2007"
    alt_label:
      - "geonode:vegetacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vegetacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vegetacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12461896
      sha256: "becbb2331c77847ac5a1629e54e874d77b7a9317bedc676eef0883bca51560f2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vegetacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24394409
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vegetacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4247211
      sha256: "ea1b2362cfe5679a7fa815c21c2c952959f51498b66a3240d06ec66ab518e859"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de vegetacion de Bolivia_ 2007

El mapa muestra los diferentes tipos de vegetación existentes en la región. Para su elaboración, se han interpretado y dibujado nuevamente los mosaicos de imágenes, los mapas topográficos y el modelo digital de elevación, para la totalidad del país. Se ha incorporado nueva información de campo, con una base más homogénea para la interpretación, como los mosaicos GEOCOVER y el modelo digital de elevación de la NASA; en este contexto, se ha vuelto a recorrer la mayor parte del país para la toma de numerosos inventarios adicionales de la vegetación en el campo, siendo una herramienta que ofrece información precisa sobre el potencial forestal ecológico y las orientaciones para la protección de la vegetación. Resultado del contrato de servicios 171 511 3000 entre THE NATURE CONSERVANCY y la empresa RUMBOL, S.R.L 2004-2006, para la elaboración del Mapa de Vegetación de Bolivia a escala 1:250 000 por Wanderley Ferreira y Gonzalo Navarro, con contraparte del Ministerio de Planificación del Desarrollo en el año 2007.

## Ficha técnica

- **Capa original:** `geonode:vegetacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vegetacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vegetacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vegetacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vegetacion`).
[^metadata]: Metadatos de geonode:vegetacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vegetacion/datapackage.json`).
