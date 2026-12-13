---
type: "Dataset"
title: "Isoyetas prec anual sacaca"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/metadata.json"
    title: "Metadatos de geonode:isoyetas_prec_anual_sacaca_4a84ed80 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isoyetas prec anual sacaca"
    alt_label:
      - "geonode:isoyetas_prec_anual_sacaca_4a84ed80"
      - "geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46591
      sha256: "3e47043b5ae3ba3606ebef2a1eb8b6b9c56f5f94c44be524908ef260c6228f6b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 124809
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42953
      sha256: "534f29b8e501bb84e102d077ae69d503c28ce50ae88fea160837924df2205f15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.567805, -18.394455, -66.138905, -17.905683]
---

# Isoyetas prec anual sacaca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_prec_anual_sacaca_4a84ed80`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.567805, -18.394455, -66.138905, -17.905683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_sacaca_4a84ed80`).
[^metadata]: Metadatos de geonode:isoyetas_prec_anual_sacaca_4a84ed80 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_sacaca_4a84ed80/datapackage.json`).
