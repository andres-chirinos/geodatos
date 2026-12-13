---
type: "Dataset"
title: "Déficit de Agua Potable en el Municipio de Montero - PTDI"
description: "El mapa muestra el porcentaje de déficit de agua potable dentro del municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/metadata.json"
    title: "Metadatos de infospie:layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Déficit de Agua Potable en el Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 859838
      sha256: "ad9dd1f94d5dc3413d4665fe7386b21a12324d1202cde216f846918f717872a4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2502225
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 242487
      sha256: "fc69b6dd0b3c307052d70a086e98c150fa850afc8d988ff5bc95d21c24ce9809"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# Déficit de Agua Potable en el Municipio de Montero - PTDI

El mapa muestra el porcentaje de déficit de agua potable dentro del municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_agua_potable_en_el_muni_132d52980db4`).
[^metadata]: Metadatos de infospie:layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_agua_potable_en_el_municipio_de_monter_p9hh9/datapackage.json`).
