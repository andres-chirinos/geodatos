---
type: "Dataset"
title: "Macroregiones 2018"
description: "Capa vectorial infospie:layer_macroregiones_arb2hh de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/metadata.json"
    title: "Metadatos de infospie:layer_macroregiones_arb2hh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Macroregiones 2018"
    alt_label:
      - "infospie:layer_macroregiones_arb2hh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9745333
      sha256: "efca615003008b7f914599edb1ac3d540c6e2e2d05f9db1bb33fc4d67d2bc235"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44139692
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2033701
      sha256: "f43959d037e297e091d353319a7f045c0549011ce540c9bc503548a7c2d1e978"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Macroregiones 2018

Capa vectorial infospie:layer_macroregiones_arb2hh de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_macroregiones_arb2hh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1778
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_arb2hh`).
[^metadata]: Metadatos de infospie:layer_macroregiones_arb2hh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_arb2hh/datapackage.json`).
