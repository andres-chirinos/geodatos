---
type: "Dataset"
title: "Población sin acceso a fuente mejorada de agua (comunidades)"
description: "“El mapa muestra la distribución espacial de la población que no tiene acceso a una fuente mejorada de agua para consumo humano. Permite identificar las áreas con mayores déficits en el acceso al agua y las brechas territoriales en la cobertura del servicio.” Al respecto, la información geográfica…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población sin acceso a fuente mejorada de agua (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1138582
      sha256: "7a6e086c03bec36f1248e3c0cb1eca44c847e8338fc132c59433d45c9904e3ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7482130
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 772374
      sha256: "88559c7999473665754c25793ec3a187ed9fe5db6a2d858f3b5056dbd7b5db2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población sin acceso a fuente mejorada de agua (comunidades)

“El mapa muestra la distribución espacial de la población que no tiene acceso a una fuente mejorada de agua para consumo humano. Permite identificar las áreas con mayores déficits en el acceso al agua y las brechas territoriales en la cobertura del servicio.” Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_acceso_a_fuente_mejo_e995f09cbbcd`).
[^metadata]: Metadatos de infospie:layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_acceso_a_fuente_mejorada_de_agua_4delti/datapackage.json`).
