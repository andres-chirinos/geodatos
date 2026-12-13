---
type: "Dataset"
title: "Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012"
description: "Porcentaje de hogares particulares por tenencia de bienes y servicios en Tecnologías de Información y Comunicación (TIC). Se entiende como hogar a la vivienda particular con personas presentes que tienen radio o equipo de sonido que recibe señales de radiodifusión utilizando frecuencias comunes com…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8052405
      sha256: "e2427f46b6e1e2ad3a23d5738ed1b15e56bc756b62d6b41b57c28656ac593fb3"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26427350
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2018272
      sha256: "12eedfe0d0e6ec3af2b436e606d4aadceb003fef45f65ecc3e202abee9b3b412"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012

Porcentaje de hogares particulares por tenencia de bienes y servicios en Tecnologías de Información y Comunicación (TIC). Se entiende como hogar a la vivienda particular con personas presentes que tienen radio o equipo de sonido que recibe señales de radiodifusión utilizando frecuencias comunes como FM/AM.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_d3c59f25f1d6`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de Hogares que Tienen Radio o Equipo de Sonido según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_tienen_radio_o_equipo_de_sonido_seg_n_municipio_2012/datapackage.json`).
