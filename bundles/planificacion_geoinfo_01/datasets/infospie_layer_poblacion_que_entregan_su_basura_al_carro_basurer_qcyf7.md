---
type: "Dataset"
title: "Población que entregan su basura al carro basurero (comunidades)"
description: "“El mapa representa la distribución territorial de la población cuyos hogares disponen sus residuos sólidos a través del servicio de recolección por carro basurero. Su análisis permite identificar los niveles de cobertura del servicio de recolección y las brechas existentes entre las distintas unid…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población que entregan su basura al carro basurero (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1224035
      sha256: "7c7d6a0cba66e3b192f7208b0d87d37aa0f83a924eedba1259d8c5b036631627"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8403305
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 614758
      sha256: "f6b49e372e33dd72afbd191d852b046f602f11fc3a2d3ea58951fae663efdee9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población que entregan su basura al carro basurero (comunidades)

“El mapa representa la distribución territorial de la población cuyos hogares disponen sus residuos sólidos a través del servicio de recolección por carro basurero. Su análisis permite identificar los niveles de cobertura del servicio de recolección y las brechas existentes entre las distintas unidades geográficas.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_entregan_su_basura_a_d12ec0ccd968`).
[^metadata]: Metadatos de infospie:layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_entregan_su_basura_al_carro_basurer_qcyf7/datapackage.json`).
