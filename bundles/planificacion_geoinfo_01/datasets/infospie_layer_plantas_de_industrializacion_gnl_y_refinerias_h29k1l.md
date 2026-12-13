---
type: "Dataset"
title: "Plantas de Industrialización, GNL y Refinerías"
description: "El mapa muestra la ubicación de las plantas de industrialización, la planta de gas natural licuado y las plantas de refinación, proveniente del Viceministerio de Industrialización, Comercialización, Transporte y Almacenaje de Hidrocarburos."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/metadata.json"
    title: "Metadatos de infospie:layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de Industrialización, GNL y Refinerías"
    alt_label:
      - "infospie:layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3173
      sha256: "c9006198cdb158bee89f45bf605baa54cab7c6b31cdd1fea081733aa1fa5c156"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2424
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20266
      sha256: "5e644c0dc41c915af09b63e8c39ba2f20a0132087239e7f2569c8bf3c50229fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.1222, -21.949317, -62.0751, -16.7476]
---

# Plantas de Industrialización, GNL y Refinerías

El mapa muestra la ubicación de las plantas de industrialización, la planta de gas natural licuado y las plantas de refinación, proveniente del Viceministerio de Industrialización, Comercialización, Transporte y Almacenaje de Hidrocarburos.

## Ficha técnica

- **Capa original:** `infospie:layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.1222, -21.949317, -62.0751, -16.7476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_industrializacion_gnl_y_6d87410c6ad7`).
[^metadata]: Metadatos de infospie:layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_industrializacion_gnl_y_refinerias_h29k1l/datapackage.json`).
