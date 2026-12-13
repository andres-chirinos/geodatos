---
type: "Dataset"
title: "Población con acceso a fuente mejorada de agua (comunidades)"
description: "“El mapa representa la distribución territorial de la población con acceso a fuentes mejoradas de agua. Su análisis permite identificar los niveles de cobertura y las brechas existentes entre las distintas unidades geográficas.” Al respecto, la información geográfica derivada del Censo de Población…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población con acceso a fuente mejorada de agua (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1147823
      sha256: "43dcab09a531be90f120597349a85d6b0a775fc33d51b50cc95d2cee3198455a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7501239
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 791141
      sha256: "edea01fc7bcd504b948592e06645b098c52260719159d1e129fb10acb03822ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población con acceso a fuente mejorada de agua (comunidades)

“El mapa representa la distribución territorial de la población con acceso a fuentes mejoradas de agua. Su análisis permite identificar los niveles de cobertura y las brechas existentes entre las distintas unidades geográficas.” Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales:
La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026.
La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales.
Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_acceso_a_fuente_mejo_30013903bd6d`).
[^metadata]: Metadatos de infospie:layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_acceso_a_fuente_mejorada_de_agua_0v83s/datapackage.json`).
