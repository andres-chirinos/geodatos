---
type: "Dataset"
title: "viviendas que cuentan con automóvil (comunidades)"
description: "“El mapa muestra la distribución espacial de las viviendas que cuentan con al menos un automóvil. Permite identificar las áreas con mayor disponibilidad de este medio de transporte y las diferencias territoriales en el acceso a la movilidad motorizada.” El Instituto Nacional de Estadísticas, Al res…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/metadata.json"
    title: "Metadatos de infospie:layer_vehiculo_rjs7ch en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "viviendas que cuentan con automóvil (comunidades)"
    alt_label:
      - "infospie:layer_vehiculo_rjs7ch"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1185792
      sha256: "e0cbb615a4d2d61ffb10366c309141f189b6200f0d7f24c300e2b2c8fb3a229b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6227612
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 466012
      sha256: "e8ddb791e6adc3a5851be7c654a4adfdada8a1a7bb668ad152f9c8418667f61d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# viviendas que cuentan con automóvil (comunidades)

“El mapa muestra la distribución espacial de las viviendas que cuentan con al menos un automóvil. Permite identificar las áreas con mayor disponibilidad de este medio de transporte y las diferencias territoriales en el acceso a la movilidad motorizada.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_vehiculo_rjs7ch`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch)[^archive]
- **Fecha de archivado:** `2026-06-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_rjs7ch`).
[^metadata]: Metadatos de infospie:layer_vehiculo_rjs7ch en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_rjs7ch/datapackage.json`).
