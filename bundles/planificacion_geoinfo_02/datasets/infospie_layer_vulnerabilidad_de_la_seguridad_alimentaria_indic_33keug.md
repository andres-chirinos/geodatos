---
type: "Dataset"
title: "Vulnerabilidad de la seguridad alimentaria - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\""
description: "Vulnerabilidad de la seguridad alimentaria - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\" Análisis integrado de contexto de la seguridad alimentaria por municipio en Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_de_la_seguridad_alimentaria__indic_33keug en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad de la seguridad alimentaria - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\""
    alt_label:
      - "infospie:layer_vulnerabilidad_de_la_seguridad_alimentaria__indic_33keug"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13278005
      sha256: "51c45a52bcf31b2545151a138e77f0ee563bac9fa9778b27bd23fab2bdd69595"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71353684
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2470937
      sha256: "3478d5590a0931aeab2affe0c424e1d998a15fe8efc5ed069a88b539a51ddf6f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Vulnerabilidad de la seguridad alimentaria - Indicadores de Contexto de Seguridad Alimentaria "ICA - 2020"

Vulnerabilidad de la seguridad alimentaria - Indicadores de Contexto de Seguridad Alimentaria "ICA - 2020"
Análisis integrado de contexto de la seguridad alimentaria por municipio en Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_de_la_seguridad_alimentaria__indic_33keug`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2200
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_seguridad_ali_3e8e8f88b6ce`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_de_la_seguridad_alimentaria__indic_33keug en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_seguridad_alimentaria_indic_33keug/datapackage.json`).
