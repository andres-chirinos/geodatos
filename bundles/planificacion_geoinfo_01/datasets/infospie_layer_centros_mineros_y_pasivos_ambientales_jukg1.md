---
type: "Dataset"
title: "Centros mineros y pasivos ambientales"
description: "El mapa presenta la ubicación de áreas donde se concentra la actividad minera pueden incluir minas e infraestructuras asociadas a la extracción y procesamiento de minerales, así como comunidades cercanas que dependen de la actividad minera para su sustento y pasivos ambientales en el territorio nac…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/metadata.json"
    title: "Metadatos de infospie:layer_centros_mineros_y_pasivos_ambientales_jukg1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros mineros y pasivos ambientales"
    alt_label:
      - "infospie:layer_centros_mineros_y_pasivos_ambientales_jukg1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 98605
      sha256: "4e4f0d62b6c99c211a06dab4c658a6f73f294177b42cb26984db091f52ce5ffd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 812553
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46707
      sha256: "640b45bfb173357c3a51f9e075e674013fadb953fee8c3b204c05cddbf09a1c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.332776, -22.084289, -65.274529, -14.75945]
---

# Centros mineros y pasivos ambientales

El mapa presenta la ubicación de áreas donde se concentra la actividad minera  pueden incluir minas e infraestructuras asociadas a la extracción y procesamiento de minerales, así como comunidades cercanas que dependen de la actividad minera para su sustento y pasivos ambientales en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_centros_mineros_y_pasivos_ambientales_jukg1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1211
- **Extensión WGS84:** `[-69.332776, -22.084289, -65.274529, -14.75945]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1`).
[^metadata]: Metadatos de infospie:layer_centros_mineros_y_pasivos_ambientales_jukg1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_y_pasivos_ambientales_jukg1/datapackage.json`).
