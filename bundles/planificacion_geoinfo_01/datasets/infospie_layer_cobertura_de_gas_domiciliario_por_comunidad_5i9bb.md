---
type: "Dataset"
title: "Cobertura de Gas Domiciliario por Comunidad"
description: "El mapa presenta localidades con cobertura de gas domiciliario, indicando el estado del servicio y el tipo de suministro."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Gas Domiciliario por Comunidad"
    alt_label:
      - "infospie:layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27214
      sha256: "164f85d32ac4a9681b994c2d7a88e84bc0b872768fe2fa7dd6611d1ac42dc4e1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 122491
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31594
      sha256: "829fc93c50b6fb5990e55aab782702da0870da493d39040740d0b6368bc3496f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.085483, -22.085273, -57.712941, -10.825658]
---

# Cobertura de Gas Domiciliario por Comunidad

El mapa presenta localidades con cobertura de gas domiciliario, indicando el estado del servicio y el tipo de suministro.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.085483, -22.085273, -57.712941, -10.825658]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_por_3225cab6bb07`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_por_comunidad_5i9bb/datapackage.json`).
