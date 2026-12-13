---
type: "Dataset"
title: "Población que entierra la basura (comunidades)"
description: "“El mapa muestra la distribución espacial de la población cuyos hogares eliminan los residuos sólidos mediante el enterramiento. Permite identificar las áreas donde esta práctica de disposición de residuos tiene mayor incidencia y las diferencias territoriales en su manejo.” El Instituto Nacional d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/metadata.json"
    title: "Metadatos de infospie:layer_la_entierran_q2yad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población que entierra la basura (comunidades)"
    alt_label:
      - "infospie:layer_la_entierran_q2yad"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1240632
      sha256: "103881a4fb345e88fc189f53ebfc186e51a384b2cf3a56896920ccd582d915ee"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7544877
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 742018
      sha256: "70ba52da9ff75693ac032510abf5e250f767b25f52dcecf71616ae6148871215"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población que entierra la basura (comunidades)

“El mapa muestra la distribución espacial de la población cuyos hogares eliminan los residuos sólidos mediante el enterramiento. Permite identificar las áreas donde esta práctica de disposición de residuos tiene mayor incidencia y las diferencias territoriales en su manejo.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_la_entierran_q2yad`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad)[^archive]
- **Fecha de archivado:** `2026-06-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_entierran_q2yad`).
[^metadata]: Metadatos de infospie:layer_la_entierran_q2yad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_entierran_q2yad/datapackage.json`).
