---
type: "Dataset"
title: "Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012"
description: "Porcentaje de la procedencia de energía eléctrica en viviendas, respecto del total de viviendas particulares con personas presentes. Toma en cuenta si el hogar dispone o accede a enérgica eléctrica para alumbrar sus viviendas, la respuesta es sí cuando dispone de: a) red pública de energía eléctric…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8054276
      sha256: "087980a5868cc6a7749aac617e3bab4f52331426903e031e0e0c7cd9bbfc6fe7"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26440898
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2041386
      sha256: "0261ca746c7ffafc67adb647eb1c4718bd8b3a1b7c746c84b59674071353755c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012

Porcentaje de la procedencia de energía eléctrica en viviendas, respecto del total de viviendas particulares con personas presentes. Toma en cuenta si el hogar dispone o accede a enérgica eléctrica para alumbrar sus viviendas, la respuesta es sí cuando dispone de: a) red pública de energía eléctrica, b) motor propio (generador), c) panel solar y d) otro.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_b8d6bbff8847`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de Hogares con disponibilidad de Energía Eléctrica según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_con_disponibilidad_de_energ_a_el_ctrica_seg_n_municipio_2012/datapackage.json`).
