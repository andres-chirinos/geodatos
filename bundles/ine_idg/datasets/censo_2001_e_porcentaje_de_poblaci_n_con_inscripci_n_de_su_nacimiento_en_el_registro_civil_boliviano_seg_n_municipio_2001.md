---
type: "Dataset"
title: "Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001"
description: "Porcentaje de personas que tienen inscrito su nacimiento ante la oficialía de registro civil."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/metadata.json"
    title: "Metadatos de CENSO_2001_E:Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001"
    alt_label:
      - "CENSO_2001_E:Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001"
      - "geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8049983
      sha256: "c88c383096052b55e0e41ef9fc351d0019eb7fe13a364664255136e7691faf16"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26423353
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1911668
      sha256: "8f916a7869a46ceafc2742c21be8ac5da836efc948c6b3bcd8d787f8c9d6c326"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001

Porcentaje de personas que tienen inscrito su nacimiento ante la oficialía de registro civil.

## Ficha técnica

- **Capa original:** `CENSO_2001_E:Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_5fcef39f5ef4`).
[^metadata]: Metadatos de CENSO_2001_E:Porcentaje de Población con Inscripción de su Nacimiento en el Registro Civil Boliviano según Municipio 2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2001/datapackage.json`).
