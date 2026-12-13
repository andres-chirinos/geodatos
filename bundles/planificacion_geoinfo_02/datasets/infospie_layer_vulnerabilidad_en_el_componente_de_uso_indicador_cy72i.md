---
type: "Dataset"
title: "Vulnerabilidad en el componente de uso - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\""
description: "La vulnerabilidad en el componente de uso se refiere a la susceptibilidad de los hogares o individuos para utilizar los alimentos de manera efectiva, asegurando una nutrición adecuada y un bienestar general. En el contexto de los Indicadores de Contexto de Seguridad Alimentaria (ICA - 2020),"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_en_el_componente_de_uso__indicador_cy72i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad en el componente de uso - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\""
    alt_label:
      - "infospie:layer_vulnerabilidad_en_el_componente_de_uso__indicador_cy72i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7897097
      sha256: "c415552fe88f6648ebc10d28c3c3b8a16f2bd7e70c477d9013df90d24326a91b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26654174
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2007405
      sha256: "348b6dff3474e288fe761b83db9bed9ac87523ea84bcab7ebe7c6d54b008f7d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Vulnerabilidad en el componente de uso - Indicadores de Contexto de Seguridad Alimentaria "ICA - 2020"

La vulnerabilidad en el componente de uso se refiere a la susceptibilidad de los hogares o individuos para utilizar los alimentos de manera efectiva, asegurando una nutrición adecuada y un bienestar general. En el contexto de los Indicadores de Contexto de Seguridad Alimentaria (ICA - 2020),

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_en_el_componente_de_uso__indicador_cy72i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 749
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_ebf442d1b6c9`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_en_el_componente_de_uso__indicador_cy72i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_uso_indicador_cy72i/datapackage.json`).
