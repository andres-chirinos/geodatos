---
type: "Dataset"
title: "Recurrencia Municipal de Incendios 2002-2023"
description: "La presente información muestra la recurrencia de incendios en todo el Estado, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_municipal_de_incendios_20022023_hzqho en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia Municipal de Incendios 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_municipal_de_incendios_20022023_hzqho"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5925840
      sha256: "f17a3a8894732b8cd4b7be87ccfb809ac4dc0d395d29e2c5d95921b53638bd11"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18782816
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1047921
      sha256: "8e5d1a4b30b095a92c2e57a364aa002c3deef27bad0521fdb628ff145c428c31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -22.882827, -57.454434, -9.669633]
---

# Recurrencia Municipal de Incendios 2002-2023

La presente información muestra la recurrencia de incendios en todo el Estado, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_municipal_de_incendios_20022023_hzqho`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 256
- **Extensión WGS84:** `[-69.574748, -22.882827, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_incendios_12e308df49f9`).
[^metadata]: Metadatos de infospie:layer_recurrencia_municipal_de_incendios_20022023_hzqho en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_incendios_20022023_hzqho/datapackage.json`).
