---
type: "Dataset"
title: "OMVS_SW_Reseau hydro"
description: "Capa vectorial omvs:Reseau hydro bv senegal de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/metadata.json"
    title: "Metadatos de omvs:Reseau hydro bv senegal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_Reseau hydro"
    alt_label:
      - "omvs:Reseau hydro bv senegal"
      - "geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53098
      sha256: "ebc2b7170a7993481c83aefab0df778fdcf91e30141c14d0088bff9ae63ef2b6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120284
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41084
      sha256: "80727181f7d5c59db48ea6901e0f686f165b57314b63eeea0a97113bb7e4fc23"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.527482, 10.47221, -7.562, 17.221382]
---

# OMVS_SW_Reseau hydro

Capa vectorial omvs:Reseau hydro bv senegal de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:Reseau hydro bv senegal`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 79
- **Extensión WGS84:** `[-16.527482, 10.47221, -7.562, 17.221382]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_reseau_hydro_bv_senegal`).
[^metadata]: Metadatos de omvs:Reseau hydro bv senegal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_reseau_hydro_bv_senegal/datapackage.json`).
