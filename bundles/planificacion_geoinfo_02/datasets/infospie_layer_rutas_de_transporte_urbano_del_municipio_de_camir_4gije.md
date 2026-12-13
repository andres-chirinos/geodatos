---
type: "Dataset"
title: "Rutas de Transporte Urbano del Municipio de Camiri - PTDI"
description: "El mapa muestra las rutas de transporte urbano dentro del Municipio de Camiri, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/metadata.json"
    title: "Metadatos de infospie:layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de Transporte Urbano del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18874
      sha256: "9effd24c3ea3ca77ea6eb099ab0e6fa05eb0a7ef504e72e2a9b4aaa97d30e4bc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57640
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24706
      sha256: "8953228def562e060c2a776987e134a18fc3c8e2323719c1c604c76c5b00a58b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.546058, -20.052433, -63.509905, -20.008114]
---

# Rutas de Transporte Urbano del Municipio de Camiri - PTDI

El mapa muestra las rutas de transporte urbano dentro del Municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-63.546058, -20.052433, -63.509905, -20.008114]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_transporte_urbano_del_mun_3ce8034f9c48`).
[^metadata]: Metadatos de infospie:layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_transporte_urbano_del_municipio_de_camir_4gije/datapackage.json`).
