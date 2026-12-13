---
type: "Dataset"
title: "SETAR_DPTAL_DIC_2018"
description: "Capa vectorial geonode:SETAR_DPTAL_DIC_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/metadata.json"
    title: "Metadatos de geonode:SETAR_DPTAL_DIC_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SETAR_DPTAL_DIC_2018"
    alt_label:
      - "geonode:SETAR_DPTAL_DIC_2018"
      - "geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1572668
      sha256: "b572e4720ec3fc4e92c764a87c5f1afbe6d861c03b45f62836869b772615bcae"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12532548
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 545119
      sha256: "bf1e079a283ec7b5ded332dfe2924ff6c0b3e291860e79612efea1d4b791b4bd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.361358, -22.864116, -62.45835, -20.705862]
---

# SETAR_DPTAL_DIC_2018

Capa vectorial geonode:SETAR_DPTAL_DIC_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:SETAR_DPTAL_DIC_2018`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27741
- **Extensión WGS84:** `[-65.361358, -22.864116, -62.45835, -20.705862]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_setar_dptal_dic_2018`).
[^metadata]: Metadatos de geonode:SETAR_DPTAL_DIC_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_setar_dptal_dic_2018/datapackage.json`).
