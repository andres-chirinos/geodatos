---
type: "Dataset"
title: "AAPS_UP_PTAR activo"
description: "Capa vectorial c_bo_aaps:public_ptar de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/metadata.json"
    title: "Metadatos de c_bo_aaps:public_ptar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AAPS_UP_PTAR activo"
    alt_label:
      - "c_bo_aaps:public_ptar"
      - "geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14083
      sha256: "fa836aefe4f42f31b05fa13d9c4266e9466755f7d651371eb35947128a48b037"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 91851
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24713
      sha256: "ee4e5ef8c944dc1795d8ce2653f67aeaf0e7fc672d17065a7fc67a9c7f23e3d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.872648, -22.759318, -60.008295, -10.991316]
---

# AAPS_UP_PTAR activo

Capa vectorial c_bo_aaps:public_ptar de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_aaps:public_ptar`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:5355`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-65.872648, -22.759318, -60.008295, -10.991316]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar`).
[^metadata]: Metadatos de c_bo_aaps:public_ptar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar/datapackage.json`).
