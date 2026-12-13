---
type: "Dataset"
title: "Capacidad del uso mayor de la tierra"
description: "El mapa presenta la capacidad de uso mayor de la tierra (CUMAT) en el territorio nacional, se basa en los efectos combinados de clima y las características permanentes de los suelos, capacidad productiva de la tierra, limitaciones en el uso de la tierra, riesgos de dañar el suelo y requerimiento de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/metadata.json"
    title: "Metadatos de infospie:layer_capacidad_del_uso_mayor_de_la_tierra_k3oky en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capacidad del uso mayor de la tierra"
    alt_label:
      - "infospie:layer_capacidad_del_uso_mayor_de_la_tierra_k3oky"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12834456
      sha256: "502dafdbfdeb39be717eb9caa5d28f3b05d9d774eac90ae1e8791d2f0595e476"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45172174
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3686673
      sha256: "91d69830ed4791a06bd1eb599fcd99f7cfd78b4e5f441bb233bc5ae330339c00"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.457901, -9.677038]
---

# Capacidad del uso mayor de la tierra

El mapa presenta la capacidad de uso mayor de la tierra (CUMAT) en el territorio nacional, se basa en los efectos combinados de clima y las características permanentes de los suelos, capacidad productiva de la tierra, limitaciones en el uso de la tierra, riesgos de dañar el suelo y requerimiento de manejo de los suelos.

## Ficha técnica

- **Capa original:** `infospie:layer_capacidad_del_uso_mayor_de_la_tierra_k3oky`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2391
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.457901, -9.677038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky`).
[^metadata]: Metadatos de infospie:layer_capacidad_del_uso_mayor_de_la_tierra_k3oky en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_del_uso_mayor_de_la_tierra_k3oky/datapackage.json`).
