---
type: "Dataset"
title: "Población con NBI no pobres (comunidades)"
description: "“El mapa muestra la distribución espacial de la población que no presenta necesidades básicas insatisfechas (NBI). Permite identificar las áreas con mejores condiciones de vida y mayores niveles de satisfacción de las necesidades básicas de la población.” Al respecto, la información geográfica deri…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_con_nbi_no_pobres_gh61dg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-18T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población con NBI no pobres (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_con_nbi_no_pobres_gh61dg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1274391
      sha256: "5457d3c8ad3f78c7df42c06c747e6a1ef17e37b5b8ebfb8d63f572b4f637611b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7925226
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 888142
      sha256: "57b504ce2f7e1847d552d1095dfe87f2c824dbfdda91dc17d8fa69b738adeece"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población con NBI no pobres (comunidades)

“El mapa muestra la distribución espacial de la población que no presenta necesidades básicas insatisfechas (NBI). Permite identificar las áreas con mejores condiciones de vida y mayores niveles de satisfacción de las necesidades básicas de la población.” Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_con_nbi_no_pobres_gh61dg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg)[^archive]
- **Fecha de archivado:** `2026-06-18`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_no_pobres_gh61dg`).
[^metadata]: Metadatos de infospie:layer_poblacion_con_nbi_no_pobres_gh61dg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_no_pobres_gh61dg/datapackage.json`).
