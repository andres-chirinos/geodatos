---
type: "Dataset"
title: "Trigo"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/metadata.json"
    title: "Metadatos de geonode:trigo_873ff523 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trigo"
    alt_label:
      - "geonode:trigo_873ff523"
      - "geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3265904
      sha256: "597b9cd7393a1fc6ad2962b4386b4d99961ba8fabff7cf93785df45a9601ccfe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9190115
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 655846
      sha256: "0e1574425d211f24c4604f0c5c1de50206ded36e2d03268c8d6f7c87e0c80853"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.212162, -22.565479, -61.129483, -14.78266]
---

# Trigo

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:trigo_873ff523`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 135
- **Extensión WGS84:** `[-69.212162, -22.565479, -61.129483, -14.78266]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_trigo_873ff523`).
[^metadata]: Metadatos de geonode:trigo_873ff523 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_trigo_873ff523/datapackage.json`).
