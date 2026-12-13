---
type: "Dataset"
title: "Vivienda particular ocupada por propietario y la esta pagando (comunidades)"
description: "“El mapa representa la distribución territorial de las viviendas particulares ocupadas por propietarios que mantienen obligaciones de pago sobre el inmueble. Su análisis permite identificar los patrones espaciales de acceso a la vivienda mediante financiamiento o adquisición a plazos.” El Instituto…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/metadata.json"
    title: "Metadatos de infospie:layer_vivienda_particular_ocupada_por_propietario_y_la__b5u2x en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vivienda particular ocupada por propietario y la esta pagando (comunidades)"
    alt_label:
      - "infospie:layer_vivienda_particular_ocupada_por_propietario_y_la__b5u2x"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1222147
      sha256: "a4283bb99db1011c7e0f8ffaa68f173a439dafb5228f5f5d61666728cff935d1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8404443
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 615897
      sha256: "ea0fc123ec62c211fe943a0a512335024675ef19266e14225192de0865104408"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Vivienda particular ocupada por propietario y la esta pagando (comunidades)

“El mapa representa la distribución territorial de las viviendas particulares ocupadas por propietarios que mantienen obligaciones de pago sobre el inmueble. Su análisis permite identificar los patrones espaciales de acceso a la vivienda mediante financiamiento o adquisición a plazos.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_vivienda_particular_ocupada_por_propietario_y_la__b5u2x`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vivienda_particular_ocupada_por_pr_a110dc46e839`).
[^metadata]: Metadatos de infospie:layer_vivienda_particular_ocupada_por_propietario_y_la__b5u2x en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vivienda_particular_ocupada_por_propietario_y_la_b5u2x/datapackage.json`).
