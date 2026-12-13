---
type: "Dataset"
title: "Población que botan la basura al río (comunidades)"
description: "“El mapa muestra la distribución espacial de la población cuyos hogares eliminan los residuos sólidos arrojándolos a ríos o cuerpos de agua. Permite identificar las áreas donde esta práctica presenta mayor incidencia y las diferencias territoriales en la gestión de residuos.” El Instituto Nacional…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_que_botan_la_basura_al_rio_tt7vx en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población que botan la basura al río (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_que_botan_la_basura_al_rio_tt7vx"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1228057
      sha256: "ac5c4783dda4c435871f96b6b8e583f7984802604b2954c58e7ffef268e325c4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8100647
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 655481
      sha256: "58720815b366a91f7ffb86ae45a6696358a021d6b5615e876fc7fad78cde9000"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población que botan la basura al río (comunidades)

“El mapa muestra la distribución espacial de la población cuyos hogares eliminan los residuos sólidos arrojándolos a ríos o cuerpos de agua. Permite identificar las áreas donde esta práctica presenta mayor incidencia y las diferencias territoriales en la gestión de residuos.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_que_botan_la_basura_al_rio_tt7vx`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx)[^archive]
- **Fecha de archivado:** `2026-06-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx`).
[^metadata]: Metadatos de infospie:layer_poblacion_que_botan_la_basura_al_rio_tt7vx en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_que_botan_la_basura_al_rio_tt7vx/datapackage.json`).
