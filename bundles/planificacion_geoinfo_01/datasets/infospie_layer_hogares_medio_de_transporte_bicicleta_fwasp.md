---
type: "Dataset"
title: "Hogares medio de transporte bicicleta (comunidades)"
description: "“El mapa representa la distribución territorial de los hogares que cuentan con bicicleta como medio de transporte. Su análisis permite identificar los patrones espaciales de acceso a este medio de movilidad no motorizada.” Al respecto, la información geográfica derivada del Censo de Población y Viv…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/metadata.json"
    title: "Metadatos de infospie:layer_hogares_medio_de_transporte_bicicleta_fwasp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares medio de transporte bicicleta (comunidades)"
    alt_label:
      - "infospie:layer_hogares_medio_de_transporte_bicicleta_fwasp"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1193759
      sha256: "eb62581e910012f403e03a1eb46e8753dc8dd1e7cb20bf5ebb602edd49e2cfd5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6879987
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 471170
      sha256: "ccb9a1ce5cd839753d7a2e56464811e7830271b3cc2d76d1899869ebb5572ea4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Hogares medio de transporte bicicleta (comunidades)

“El mapa representa la distribución territorial de los hogares que cuentan con bicicleta como medio de transporte. Su análisis permite identificar los patrones espaciales de acceso a este medio de movilidad no motorizada.” Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_hogares_medio_de_transporte_bicicleta_fwasp`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp)[^archive]
- **Fecha de archivado:** `2026-06-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp`).
[^metadata]: Metadatos de infospie:layer_hogares_medio_de_transporte_bicicleta_fwasp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hogares_medio_de_transporte_bicicleta_fwasp/datapackage.json`).
