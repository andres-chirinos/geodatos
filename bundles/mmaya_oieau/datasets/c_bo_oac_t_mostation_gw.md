---
type: "Dataset"
title: "OAC_MO_JICA ground water monitoring network"
description: "Capa vectorial c_bo_oac:t_mostation_gw de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/metadata.json"
    title: "Metadatos de c_bo_oac:t_mostation_gw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_MO_JICA ground water monitoring network"
    alt_label:
      - "c_bo_oac:t_mostation_gw"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 85400
      sha256: "1d1484c62b69a57d13fad63840e3d1db350509cb27efc303f58517ae6e805b87"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1276130
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48572
      sha256: "0d0695b84d64ec61ea1b40f9c58d46c43e9c41db4c58d576e3e7b0eebd74eec6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.84208, -17.67444, -65.78224, -17.31885]
---

# OAC_MO_JICA ground water monitoring network

Capa vectorial c_bo_oac:t_mostation_gw de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:t_mostation_gw`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1495
- **Extensión WGS84:** `[-66.84208, -17.67444, -65.78224, -17.31885]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_t_mostation_gw`).
[^metadata]: Metadatos de c_bo_oac:t_mostation_gw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_t_mostation_gw/datapackage.json`).
