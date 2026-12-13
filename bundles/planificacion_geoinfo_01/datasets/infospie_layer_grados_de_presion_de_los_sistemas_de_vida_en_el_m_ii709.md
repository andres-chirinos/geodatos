---
type: "Dataset"
title: "Grados de Presión de los Sistemas de Vida en el Municipio de Camiri - PTDI"
description: "El mapa muestra los niveles de grados de presión en los sistemas de vida en el municipio de Camiri, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/metadata.json"
    title: "Metadatos de infospie:layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grados de Presión de los Sistemas de Vida en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41715
      sha256: "2899abb5a1d2f4cab05e901f2d0f5719b89d492e76867ea1b3d387aadf1385bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 148312
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83009
      sha256: "62330cc06b23a1b58898dc7236938f07b7c0599eebd48f02ae194c10f5b9914b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Grados de Presión de los Sistemas de Vida en el Municipio de Camiri - PTDI

El mapa muestra los niveles de grados de presión en los sistemas de vida en el municipio de Camiri, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_grados_de_presion_de_los_sistemas_8a1da5908793`).
[^metadata]: Metadatos de infospie:layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_grados_de_presion_de_los_sistemas_de_vida_en_el_m_ii709/datapackage.json`).
