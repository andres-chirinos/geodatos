---
type: "Dataset"
title: "OAC_RISK_Inundación"
description: "Capa vectorial c_bo_oac:2_inundación de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/metadata.json"
    title: "Metadatos de c_bo_oac:2_inundación en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_RISK_Inundación"
    alt_label:
      - "c_bo_oac:2_inundación"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1662331
      sha256: "e1beba3af6714ffa34cbc02ca24fbbf8ba3ff27d7e47d44778872938cbf58399"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5485161
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 785571
      sha256: "ad4d7ebf37ebd4ab0b6f931c80b82712fc28875e85f041c3b4d205d1649c4c6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005947, -18.681702, -64.188284, -15.726798]
---

# OAC_RISK_Inundación

Capa vectorial c_bo_oac:2_inundación de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:2_inundación`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2740
- **Extensión WGS84:** `[-67.005947, -18.681702, -64.188284, -15.726798]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_2_inundaci_n`).
[^metadata]: Metadatos de c_bo_oac:2_inundación en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_2_inundaci_n/datapackage.json`).
