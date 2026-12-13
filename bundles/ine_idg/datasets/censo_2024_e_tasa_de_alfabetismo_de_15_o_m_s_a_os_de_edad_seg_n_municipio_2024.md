---
type: "Dataset"
title: "Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024"
description: "Porcentaje de la población de 15 o más años de edad que sabe leer y escribir."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050843
      sha256: "6f6c0cebb28a4a0d15f7f2a01a1b9bd2fba87b115d9ec3b11825da0807b42edb"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26418831
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1973844
      sha256: "7aa5e077943265c82861dbe2430403276c393e0c93a025d059bb33d21684bbc9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024

Porcentaje de la población de 15 o más años de edad que sabe leer y escribir.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_af1d61a70ddc`).
[^metadata]: Metadatos de CENSO_2024_E:Tasa de Alfabetismo de 15 o más años de Edad según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_de_alfabetismo_de_15_o_m_s_a_os_de_edad_seg_n_municipio_2024/datapackage.json`).
