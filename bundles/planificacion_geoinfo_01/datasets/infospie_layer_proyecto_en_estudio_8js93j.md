---
type: "Dataset"
title: "Proyecto en Estudio"
description: "Proyectos en Estudio del Sector de Electricidad y Energías Renovables, se enfoca en iniciativas que promuevan el desarrollo sostenible y la adopción de tecnologías limpias para la generación de energía. Estos proyectos abarcan diversas áreas, incluyendo la generación de electricidad mediante fuente…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/metadata.json"
    title: "Metadatos de infospie:layer_proyecto_en_estudio_8js93j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyecto en Estudio"
    alt_label:
      - "infospie:layer_proyecto_en_estudio_8js93j"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3866
      sha256: "db032957a60965d67a031d9c067bb5ed7f7e15a167d21963b80a7ef6c37c242d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2673
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21645
      sha256: "d6c073ea7f7866b5bacc7245a19a35e316b7c8ec93f5477a0b1d9ac5fc643d8f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.360446, -18.381715, -63.154441, -16.641625]
---

# Proyecto en Estudio

Proyectos en Estudio del Sector de Electricidad y Energías Renovables, se enfoca en iniciativas que promuevan el desarrollo sostenible y la adopción de tecnologías limpias para la generación de energía. Estos proyectos abarcan diversas áreas, incluyendo la generación de electricidad mediante fuentes renovables como la solar, eólica, hidráulica y biomasa, así como la implementación de sistemas de almacenamiento de energía y redes inteligentes.

## Ficha técnica

- **Capa original:** `infospie:layer_proyecto_en_estudio_8js93j`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.360446, -18.381715, -63.154441, -16.641625]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyecto_en_estudio_8js93j`).
[^metadata]: Metadatos de infospie:layer_proyecto_en_estudio_8js93j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyecto_en_estudio_8js93j/datapackage.json`).
