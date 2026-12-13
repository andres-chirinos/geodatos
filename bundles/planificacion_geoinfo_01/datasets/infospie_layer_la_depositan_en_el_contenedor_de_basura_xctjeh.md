---
type: "Dataset"
title: "La depositan en el contenedor de basura (comunidades)"
description: "“El mapa representa la distribución territorial de los hogares que utilizan contenedores de basura para la disposición de sus residuos sólidos. Su análisis permite identificar los niveles de cobertura de este servicio y las brechas existentes entre las distintas unidades geográficas.” El Instituto…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/metadata.json"
    title: "Metadatos de infospie:layer_la_depositan_en_el_contenedor_de_basura_xctjeh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "La depositan en el contenedor de basura (comunidades)"
    alt_label:
      - "infospie:layer_la_depositan_en_el_contenedor_de_basura_xctjeh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1226154
      sha256: "86665f1c7f556470054030f05ef3cdb4319503c0c449cc61200dad9fd227ea72"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8189530
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 648639
      sha256: "a57a3e28cf5c92976fe5fbe7ad1d841a81a6a87e0f8f0ef4f715666fd78d2eb8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# La depositan en el contenedor de basura (comunidades)

“El mapa representa la distribución territorial de los hogares que utilizan contenedores de basura para la disposición de sus residuos sólidos. Su análisis permite identificar los niveles de cobertura de este servicio y las brechas existentes entre las distintas unidades geográficas.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_la_depositan_en_el_contenedor_de_basura_xctjeh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh)[^archive]
- **Fecha de archivado:** `2026-06-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh`).
[^metadata]: Metadatos de infospie:layer_la_depositan_en_el_contenedor_de_basura_xctjeh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_la_depositan_en_el_contenedor_de_basura_xctjeh/datapackage.json`).
