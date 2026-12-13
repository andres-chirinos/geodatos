---
type: "Dataset"
title: "Riesgo de Inundación en el Municipio de Camiri - PTDI"
description: "El mapa describe los sectores con sus niveles de riesgo a inundaciones en el municipio de Camiri, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_inundacion_en_el_municipio_de_camiri__p_8a99d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Inundación en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_riesgo_de_inundacion_en_el_municipio_de_camiri__p_8a99d"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65673
      sha256: "521e9e5425b0344806d6da81d647d82153ea29bb99a232685ee7eaf27dbd7d17"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 775713
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57203
      sha256: "f19e313e76a9585a8d53c16459f7a4c920b14beaf49e12f14f4ea6bd0e012001"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.6888, -20.156927, -63.340456, -19.879748]
---

# Riesgo de Inundación en el Municipio de Camiri - PTDI

El mapa describe los sectores con sus niveles de riesgo a inundaciones en el municipio de Camiri, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_inundacion_en_el_municipio_de_camiri__p_8a99d`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-63.6888, -20.156927, -63.340456, -19.879748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_0bd25db86671`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_inundacion_en_el_municipio_de_camiri__p_8a99d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_camiri_p_8a99d/datapackage.json`).
