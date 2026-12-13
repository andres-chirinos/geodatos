---
type: "Dataset"
title: "Subcuencas del Municipio de Montero - PTDI"
description: "El mapa muestra la división por subcuencas en el municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/metadata.json"
    title: "Metadatos de infospie:layer_subcuencas_del_municipio_de_montero__ptdi_novrq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subcuencas del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_subcuencas_del_municipio_de_montero__ptdi_novrq"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20567
      sha256: "e5235f20137da1622d97b67573b7db4520e19be2bdaf69649a983ef2c42d68c3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63434
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38353
      sha256: "4d3761bc77c56b206ae1b2ed4da926e0ec92a818ae77974c7b76fc4614f7cbdc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.335633, -17.426975, -63.128178, -17.254645]
---

# Subcuencas del Municipio de Montero - PTDI

El mapa muestra la división por subcuencas en el municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_subcuencas_del_municipio_de_montero__ptdi_novrq`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-63.335633, -17.426975, -63.128178, -17.254645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq`).
[^metadata]: Metadatos de infospie:layer_subcuencas_del_municipio_de_montero__ptdi_novrq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subcuencas_del_municipio_de_montero_ptdi_novrq/datapackage.json`).
