---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Área Urbana Tomatitas_ Bolivia"
description: "El mapa muestra la georreferenciación e información del área urbana homologado de Tomatitas del Plan Director de la Cuenca del Río Guadalquivir. Dato obtenido del Viceministerio de Recursos Hídricos y Riego a julio del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/metadata.json"
    title: "Metadatos de geonode:area_urb_tomatitas_homologado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Área Urbana Tomatitas_ Bolivia"
    alt_label:
      - "geonode:area_urb_tomatitas_homologado"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4882
      sha256: "1c115c890cafb48c39018ab72f10bb1f2ff6dfb0c11e98192752a8dfdaa044d2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5082
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18514
      sha256: "47f561d81f6a7f28413d0618b964d7137bba0ef815c4830a5bacb235c3fbdea6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.794047, -21.511786, -64.756661, -21.475512]
---

# Plan Director de la Cuenca Río Guadalquivir - Área Urbana Tomatitas_ Bolivia

El mapa muestra la georreferenciación e información del área urbana homologado de Tomatitas del Plan Director de la Cuenca del Río Guadalquivir. Dato obtenido del Viceministerio de Recursos Hídricos y Riego a julio del 2019.

## Ficha técnica

- **Capa original:** `geonode:area_urb_tomatitas_homologado`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.794047, -21.511786, -64.756661, -21.475512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_tomatitas_homologado`).
[^metadata]: Metadatos de geonode:area_urb_tomatitas_homologado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_tomatitas_homologado/datapackage.json`).
