---
type: "Dataset"
title: "Fuchsianana"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/metadata.json"
    title: "Metadatos de geonode:fuchsianana_fb8ae325 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fuchsianana"
    alt_label:
      - "geonode:fuchsianana_fb8ae325"
      - "geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7234
      sha256: "c48bac4cd689f61b7ba88f812746fdd001b20a00e5b1414ed019477550cd0969"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 128327
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24945
      sha256: "4dec12929b8056945c62a5d8262b17468299bbb8d02710b5a60c72536bcf2942"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.724994, -17.866664, -64.174994, -16.366664]
---

# Fuchsianana

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:fuchsianana_fb8ae325`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-66.724994, -17.866664, -64.174994, -16.366664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fuchsianana_fb8ae325`).
[^metadata]: Metadatos de geonode:fuchsianana_fb8ae325 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fuchsianana_fb8ae325/datapackage.json`).
