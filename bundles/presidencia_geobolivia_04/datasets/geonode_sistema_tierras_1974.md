---
type: "Dataset"
title: "Mapa de los sistemas de tierras_ Bolivia 1974"
description: "Este mapa histórico, define 208 sistemas de tierra, descritos en base a sus características de ubicación, área fisiografía, altitud, geología, hidrología, clima, suelos, vegetación, potencial agrícola y de producción animal de cada sistema. Elaborado por la Misión Británica en Agricultura Tropical…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/metadata.json"
    title: "Metadatos de geonode:sistema_tierras_1974 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de los sistemas de tierras_ Bolivia 1974"
    alt_label:
      - "geonode:sistema_tierras_1974"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1713824
      sha256: "1850c115ba1f4c33cbe843c359d5878086d3248333f04878e41beb1c85a33d23"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5193675
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 385614
      sha256: "b2382064e313374b0fe9117def6ff4c7bdacc04a6c560f741b0be51c8ec0e019"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040943, -22.967821, -57.427124, -9.664786]
---

# Mapa de los sistemas de tierras_ Bolivia 1974

Este mapa histórico, define 208 sistemas de tierra, descritos en base a sus características de ubicación, área fisiografía, altitud, geología, hidrología, clima, suelos, vegetación, potencial agrícola y de producción animal de cada sistema. Elaborado por la Misión Británica en Agricultura Tropical del Directorate of Overseas Surveys, en colaboración con el Ministerio de Agricultura y el Instituto Nacional de Reforma Agraria y publicado junto al libro "El potencial agricola del uso de la tierra en Bolivia" en el año 1974 a escala 1:1750000.

## Ficha técnica

- **Capa original:** `geonode:sistema_tierras_1974`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-70.040943, -22.967821, -57.427124, -9.664786]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistema_tierras_1974`).
[^metadata]: Metadatos de geonode:sistema_tierras_1974 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistema_tierras_1974/datapackage.json`).
