---
type: "Dataset"
title: "Mapa de áreas protegidas nacionales_ Bolivia 2002"
description: "Este mapa muestra la distribución geográfica de las diferentes áreas protegidas a nivel nacional que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/metadata.json"
    title: "Metadatos de geonode:aps_nacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas nacionales_ Bolivia 2002"
    alt_label:
      - "geonode:aps_nacional"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 533609
      sha256: "eda4f35b3fa6a9833c9583b38f6e4f5f9e6e580dda1e5f8ea2c8f2ef7f9db2e4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1223940
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104812
      sha256: "866c232db428bebc9fe4033c65ae55eca0e1bd0df6681e41dec61a6797555188"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Mapa de áreas protegidas nacionales_ Bolivia 2002

Este mapa muestra la distribución geográfica de las diferentes áreas protegidas a nivel nacional que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Estado por norma. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:aps_nacional`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_nacional`).
[^metadata]: Metadatos de geonode:aps_nacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_nacional/datapackage.json`).
