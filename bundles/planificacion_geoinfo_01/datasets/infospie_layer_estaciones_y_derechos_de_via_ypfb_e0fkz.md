---
type: "Dataset"
title: "Estaciones y Derechos de Vía - YPFB"
description: "El mapa presenta la ubicación de las estaciones y los derechos de vía proporcionados por YPFB, ubicados dentro del trazado del Gasoducto Transboliviano (GTB)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_y_derechos_de_via__ypfb_e0fkz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones y Derechos de Vía - YPFB"
    alt_label:
      - "infospie:layer_estaciones_y_derechos_de_via__ypfb_e0fkz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3341
      sha256: "14791e790a5ca6117fcf015a96a182495884aebf05101dc99e20f72b1241ad79"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2801
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18964
      sha256: "ef6a93be75f15e7ae914e580d5ac57f72fa79a1e6023f76197b9aa4a32502dce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.902627, -19.109793, -57.81911, -18.190367]
---

# Estaciones y Derechos de Vía - YPFB

El mapa presenta la ubicación de las estaciones y los derechos de vía proporcionados por YPFB, ubicados dentro del trazado del Gasoducto Transboliviano (GTB).

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_y_derechos_de_via__ypfb_e0fkz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-62.902627, -19.109793, -57.81911, -18.190367]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz`).
[^metadata]: Metadatos de infospie:layer_estaciones_y_derechos_de_via__ypfb_e0fkz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_y_derechos_de_via_ypfb_e0fkz/datapackage.json`).
