---
type: "Dataset"
title: "OMVS_AD_Unites Aministratives"
description: "Découpage administratif aux échelles R1 et R2 des quatre États membres de l'OMVS."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_t_adreg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_t_adreg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/metadata.json"
    title: "Metadatos de omvs:t_adreg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_AD_Unites Aministratives"
    alt_label:
      - "omvs:t_adreg"
      - "geodatosbolivia_mmaya_oieau_omvs_t_adreg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_t_adreg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1023721
      sha256: "3c7563f1c9e9abd13dcd9ebb0c3c6bd2740a863868f0195b35bb9603b5164929"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_t_adreg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12156854
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_t_adreg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 451342
      sha256: "587d0fa85b0806b380ea134c439d2354a2fabc0ef1848f72a94585306db8f3df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-17.543186, 7.193553, 4.244968, 27.298071]
---

# OMVS_AD_Unites Aministratives

Découpage administratif aux échelles R1 et R2 des quatre États membres de l'OMVS.

## Ficha técnica

- **Capa original:** `omvs:t_adreg`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_t_adreg`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_t_adreg)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 221
- **Extensión WGS84:** `[-17.543186, 7.193553, 4.244968, 27.298071]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_t_adreg) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_t_adreg`).
[^metadata]: Metadatos de omvs:t_adreg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_t_adreg/datapackage.json`).
