---
type: "Dataset"
title: "Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050853
      sha256: "a95c913a31dbf39e03738a9ff4278ea1fc993259fd2f0db8cb3f2eb40a57f2f7"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26429166
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1946187
      sha256: "49cd3df82a7e2c91caf0d146d3b2f92a313e80effb4314cf82f6cfc2248eb968"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012

Porcentaje de personas que tienen inscrito su nacimiento ante la oficialía de registro civil.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_naci_6b754b4763d6`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de Población con Inscripción de su Nacimiento en el registro Civil Boliviano según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_con_inscripci_n_de_su_nacimiento_en_el_registro_civil_boliviano_seg_n_municipio_2012/datapackage.json`).
