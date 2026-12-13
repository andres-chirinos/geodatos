---
type: "Dataset"
title: "Densidad aparente de suelos"
description: "El mapa presenta la densidad aparente que expresa el cociente entre la masa del material y su volumen aparente, el cual incluye los huecos que se encuentran entre el material."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/metadata.json"
    title: "Metadatos de infospie:layer_densidad_aparente_de_suelos_txuzj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad aparente de suelos"
    alt_label:
      - "infospie:layer_densidad_aparente_de_suelos_txuzj"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11180591
      sha256: "ac5ab3d1b6a8cf240aacd6347b3bc07328df4e32f5a68ad4e67ef6ae9bde72aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40687683
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6300487
      sha256: "1961e0d6906705b55f1ef505e58ad4b973a60afbb0606b0933f171425cea8041"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645084, -22.904238, -57.454434, -9.673519]
---

# Densidad aparente de suelos

El mapa presenta la densidad aparente que  expresa el cociente entre la masa del material y su volumen aparente, el cual incluye los huecos que se encuentran entre el material.

## Ficha técnica

- **Capa original:** `infospie:layer_densidad_aparente_de_suelos_txuzj`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1222
- **Extensión WGS84:** `[-69.645084, -22.904238, -57.454434, -9.673519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_densidad_aparente_de_suelos_txuzj`).
[^metadata]: Metadatos de infospie:layer_densidad_aparente_de_suelos_txuzj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_densidad_aparente_de_suelos_txuzj/datapackage.json`).
