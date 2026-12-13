---
type: "Dataset"
title: "Viviendas particulares ocupada con personas con hacinamiento alto por dormitorio (comunidades)"
description: "“El mapa representa la concentración de viviendas particulares ocupadas con personas que registran altos niveles de hacinamiento por dormitorio, permitiendo identificar las zonas con mayores limitaciones de espacio habitacional.” El Instituto Nacional de Estadísticas, Al respecto, la información ge…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/metadata.json"
    title: "Metadatos de infospie:layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas particulares ocupada con personas con hacinamiento alto por dormitorio (comunidades)"
    alt_label:
      - "infospie:layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1261284
      sha256: "b5983eced2dcbe34c4d0828e8a38caa14264f82e1a8b1097df9a7085e1b12747"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8464293
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 768224
      sha256: "5506a72224fc429136bc4733c07788aacc43aaa0122aa88d446c513a30cf6e00"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Viviendas particulares ocupada con personas con hacinamiento alto por dormitorio (comunidades)

“El mapa representa la concentración de viviendas particulares ocupadas con personas que registran altos niveles de hacinamiento por dormitorio, permitiendo identificar las zonas con mayores limitaciones de espacio habitacional.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_particulares_ocupada_con_0b837c43dfda`).
[^metadata]: Metadatos de infospie:layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_particulares_ocupada_con_personas_con_h_i21b3/datapackage.json`).
