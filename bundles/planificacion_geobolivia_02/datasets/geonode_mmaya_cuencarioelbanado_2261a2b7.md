---
type: "Dataset"
title: "Área Protegida y área Natural de Manejo Integrado \"Cuenca del Río Bañado\" - GAM Monteagudo"
description: "Información geográfica del Área Protegida Municipal de la \"Cuenca del Río Bañado\", creada mediante la Ordenanza Municipal Nº 74/04 de fecha 16 de diciembre de 2004. Categorizada como Área Natural de Manejo Integrado."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/metadata.json"
    title: "Metadatos de geonode:mmaya_cuencarioelbanado_2261a2b7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida y área Natural de Manejo Integrado \"Cuenca del Río Bañado\" - GAM Monteagudo"
    alt_label:
      - "geonode:mmaya_cuencarioelbanado_2261a2b7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65863
      sha256: "cd19245620d1f5e6fb4aeb0433c45aeaab8dcb5a169aeaba6c80b8af30a02e25"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 207801
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36972
      sha256: "84a58cf60177fc7b5d6c25c1c3631d3507ab06ab581487c4e0020e8ec0709153"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.133235, -20.167528, -63.81948, -19.68415]
---

# Área Protegida y área Natural de Manejo Integrado "Cuenca del Río Bañado" - GAM Monteagudo

Información geográfica del Área Protegida Municipal de la "Cuenca del Río Bañado", creada mediante la Ordenanza Municipal Nº 74/04 de fecha 16 de diciembre de 2004. Categorizada como Área Natural de Manejo Integrado.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cuencarioelbanado_2261a2b7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.133235, -20.167528, -63.81948, -19.68415]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cuencarioelbanado_2261a2b7`).
[^metadata]: Metadatos de geonode:mmaya_cuencarioelbanado_2261a2b7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cuencarioelbanado_2261a2b7/datapackage.json`).
