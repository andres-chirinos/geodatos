---
type: "Dataset"
title: "OAC_AD_Rocha_Capital_municipal"
description: "Capa vectorial c_bo_oac:Rocha_Capital_municipal de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/metadata.json"
    title: "Metadatos de c_bo_oac:Rocha_Capital_municipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_AD_Rocha_Capital_municipal"
    alt_label:
      - "c_bo_oac:Rocha_Capital_municipal"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8707
      sha256: "82dbafcedd98aacfdefbac06098cca30548d84d16fdc33068e543c6d7c2967c7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23025
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28479
      sha256: "7abc1727ae99f8b85fe03ce516b68bdfa3e31b2d9ef1745c07eedd61e9960dc5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.817676, -18.32161, -64.348378, -16.838027]
---

# OAC_AD_Rocha_Capital_municipal

Capa vectorial c_bo_oac:Rocha_Capital_municipal de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:Rocha_Capital_municipal`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-66.817676, -18.32161, -64.348378, -16.838027]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_capital_municipal`).
[^metadata]: Metadatos de c_bo_oac:Rocha_Capital_municipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_capital_municipal/datapackage.json`).
