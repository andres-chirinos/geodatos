---
type: "Dataset"
title: "Unidades Hídricas (Balance Hidrico 1980-2020)"
description: "El mapa presenta información de cobertura de Balance Hídrico, clasificada por precipitación."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/metadata.json"
    title: "Metadatos de infospie:layer_unidades_hidricas_balance_hidrico_19802020_dooua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hídricas (Balance Hidrico 1980-2020)"
    alt_label:
      - "infospie:layer_unidades_hidricas_balance_hidrico_19802020_dooua"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21798076
      sha256: "089a9eb9f3a548fe1ef84b515cd4aa4a00438c003e1c006461c7596fb09ae589"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 75356226
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3549656
      sha256: "2b32728b72cd27577599365577318c56c58d6df36acefb853195b46851d975bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644402, -22.898076, -57.454433, -9.671131]
---

# Unidades Hídricas (Balance Hidrico 1980-2020)

El mapa presenta información de cobertura de Balance Hídrico, clasificada por precipitación.

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_hidricas_balance_hidrico_19802020_dooua`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 744
- **Extensión WGS84:** `[-69.644402, -22.898076, -57.454433, -9.671131]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua`).
[^metadata]: Metadatos de infospie:layer_unidades_hidricas_balance_hidrico_19802020_dooua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidricas_balance_hidrico_19802020_dooua/datapackage.json`).
