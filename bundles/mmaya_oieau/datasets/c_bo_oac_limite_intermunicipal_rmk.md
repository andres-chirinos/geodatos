---
type: "Dataset"
title: "OAC_AD_Limites_aire_metropolitaine_departement"
description: "Capa vectorial c_bo_oac:limite_intermunicipal_rmk de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/metadata.json"
    title: "Metadatos de c_bo_oac:limite_intermunicipal_rmk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_AD_Limites_aire_metropolitaine_departement"
    alt_label:
      - "c_bo_oac:limite_intermunicipal_rmk"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 68725
      sha256: "865292fcda391ee1b9119be2048c23471fbbf4fbfc44ff0551638b2451e4da70"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 238804
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60373
      sha256: "c382650d267233d081f24edb5967085ae141c7d0184600ff348bbc27da0f3cb3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.517434, -17.703328, -65.77803, -16.919571]
---

# OAC_AD_Limites_aire_metropolitaine_departement

Capa vectorial c_bo_oac:limite_intermunicipal_rmk de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:limite_intermunicipal_rmk`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.517434, -17.703328, -65.77803, -16.919571]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_intermunicipal_rmk`).
[^metadata]: Metadatos de c_bo_oac:limite_intermunicipal_rmk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_intermunicipal_rmk/datapackage.json`).
