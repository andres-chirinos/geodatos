---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Concesiones Mineras (Cuadrículas)"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información de Concesiones Mineras por Cuadriculas en la Cuenca del Plan Director del Río Grande."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/metadata.json"
    title: "Metadatos de geonode:conceciones_mineras_cuadricula en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Concesiones Mineras (Cuadrículas)"
    alt_label:
      - "geonode:conceciones_mineras_cuadricula"
      - "geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 206863
      sha256: "9266c5072b4ca5b14698f749404cbe4eabdaf920597373d8772c885862ea09a7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 994786
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 153686
      sha256: "0ae1a8886ef25f96ba9fa199fd7cf0254e454fc694206e91368c6dcea62d3a4c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.869431, -19.94413, -62.670004, -17.003216]
---

# Plan Director Cuenca Río Grande - Concesiones Mineras (Cuadrículas)

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información de Concesiones Mineras por Cuadriculas en la Cuenca  del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:conceciones_mineras_cuadricula`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1440
- **Extensión WGS84:** `[-66.869431, -19.94413, -62.670004, -17.003216]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_conceciones_mineras_cuadricula`).
[^metadata]: Metadatos de geonode:conceciones_mineras_cuadricula en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conceciones_mineras_cuadricula/datapackage.json`).
