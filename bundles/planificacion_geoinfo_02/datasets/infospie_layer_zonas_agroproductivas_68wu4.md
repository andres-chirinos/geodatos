---
type: "Dataset"
title: "Zonas agroproductivas"
description: "El mapa presenta las zonas agroproductivas según el Ministerio de Desarrollo Rural y Tierras categorizadas por su tipo en territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/metadata.json"
    title: "Metadatos de infospie:layer_zonas_agroproductivas_68wu4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas agroproductivas"
    alt_label:
      - "infospie:layer_zonas_agroproductivas_68wu4"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9017877
      sha256: "5ea02aad987ad734ead6df856aaa874cf3d1a8aab7e7c961d786a4b8279ff34f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37720950
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2258378
      sha256: "5a3745f4b4a27063f7aa1857dd88066c7b5665240d6a6b3305ee7e0d7c567d65"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644495, -22.898048, -57.454468, -9.669658]
---

# Zonas agroproductivas

El mapa presenta  las zonas agroproductivas según el Ministerio de Desarrollo Rural y Tierras categorizadas por su tipo en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_zonas_agroproductivas_68wu4`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6485
- **Extensión WGS84:** `[-69.644495, -22.898048, -57.454468, -9.669658]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_agroproductivas_68wu4`).
[^metadata]: Metadatos de infospie:layer_zonas_agroproductivas_68wu4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_agroproductivas_68wu4/datapackage.json`).
