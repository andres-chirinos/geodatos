---
type: "Dataset"
title: "Viviendas Alquiladas (comunidades)"
description: "“El mapa muestra la distribución espacial de las viviendas particulares ocupadas bajo la modalidad de alquiler. Permite identificar las áreas con mayor presencia de esta forma de tenencia y las diferencias territoriales en el acceso a la vivienda.” El Instituto Nacional de Estadísticas, Al respecto…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/metadata.json"
    title: "Metadatos de infospie:layer_viviendas_alquiladas_jgr6a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Alquiladas (comunidades)"
    alt_label:
      - "infospie:layer_viviendas_alquiladas_jgr6a"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1225509
      sha256: "9be8770ea4b0bf0d48fa648058d20fed3fd56e2dae41775057d6dd61d04cf47c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7717745
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 645481
      sha256: "57cf1f7d5740b253293f3da75a7e3a3cd79f77ac4c367efd1452f89307d77f0a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Viviendas Alquiladas (comunidades)

“El mapa muestra la distribución espacial de las viviendas particulares ocupadas bajo la modalidad de alquiler. Permite identificar las áreas con mayor presencia de esta forma de tenencia y las diferencias territoriales en el acceso a la vivienda.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_viviendas_alquiladas_jgr6a`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a)[^archive]
- **Fecha de archivado:** `2026-06-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_alquiladas_jgr6a`).
[^metadata]: Metadatos de infospie:layer_viviendas_alquiladas_jgr6a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_alquiladas_jgr6a/datapackage.json`).
