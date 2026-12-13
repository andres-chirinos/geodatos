---
type: "Dataset"
title: "Población con seguro de salud privado (comunidades)"
description: "“El mapa representa la distribución territorial de la población que cuenta con un seguro de salud privado. Su análisis permite identificar los niveles de cobertura y la variación espacial del acceso a servicios privados de aseguramiento en salud.” El Instituto Nacional de Estadísticas, Al respecto,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_con_seguro_de_salud_privado_9z4gv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población con seguro de salud privado (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_con_seguro_de_salud_privado_9z4gv"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1222090
      sha256: "43a7f30733c435b3da6c08385007098bc31e86efcbaf4b6e2879d1827bf1c6dd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8099631
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 654828
      sha256: "9ff69f6a2e483dc2a788a1f270693aff0049915cf8d686c2ebf7984a94559231"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población con seguro de salud privado (comunidades)

“El mapa representa la distribución territorial de la población que cuenta con un seguro de salud privado. Su análisis permite identificar los niveles de cobertura y la variación espacial del acceso a servicios privados de aseguramiento en salud.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_con_seguro_de_salud_privado_9z4gv`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv)[^archive]
- **Fecha de archivado:** `2026-06-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv`).
[^metadata]: Metadatos de infospie:layer_poblacion_con_seguro_de_salud_privado_9z4gv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_seguro_de_salud_privado_9z4gv/datapackage.json`).
