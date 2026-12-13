---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Área Urbana San Lorenzo_ Bolivia"
description: "El mapa muestra la georreferenciación e información del área urbana San Lorenzo homologado del Plan Director de la Cuenca del Río Guadalquivir. Dato obtenido del Viceministerio de Recursos Hídricos y Riego a julio del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/metadata.json"
    title: "Metadatos de geonode:area_urb_sanlorenzo_homologado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Área Urbana San Lorenzo_ Bolivia"
    alt_label:
      - "geonode:area_urb_sanlorenzo_homologado"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3289
      sha256: "a39a3e296be57d142d5d669177b7ed0b133a296a32c4f88a0a3b5f68a10327ce"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1723
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17340
      sha256: "029f1c20bb112727b1e8c2ef8a09dd9ed8eb8436e72f3faa20667685f70edfe1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.759289, -21.425564, -64.742121, -21.41077]
---

# Plan Director de la Cuenca Río Guadalquivir - Área Urbana San Lorenzo_ Bolivia

El mapa muestra la georreferenciación e información del área urbana San Lorenzo homologado del Plan Director de la Cuenca del Río Guadalquivir. Dato obtenido del Viceministerio de Recursos Hídricos y Riego a julio del 2019.

## Ficha técnica

- **Capa original:** `geonode:area_urb_sanlorenzo_homologado`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.759289, -21.425564, -64.742121, -21.41077]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_sanlorenzo_homologado`).
[^metadata]: Metadatos de geonode:area_urb_sanlorenzo_homologado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_sanlorenzo_homologado/datapackage.json`).
