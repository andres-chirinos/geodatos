---
type: "Dataset"
title: "BO_SW_25_UH_Estrategicas"
description: "Capa vectorial c_bo:25_UH_Estrategicas_ de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/metadata.json"
    title: "Metadatos de c_bo:25_UH_Estrategicas_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_SW_25_UH_Estrategicas"
    alt_label:
      - "c_bo:25_UH_Estrategicas_"
      - "geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9767525
      sha256: "ed8082b144a1fc8e9dfded63c4bbc96ffcf4166a3fee4fb175adf976e47677a5"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24465685
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 895929
      sha256: "9c858a4852eed91deb7a597535db17ca0f6e375d82c1ce56edfb3eef3309788a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.910435, -57.771573, -10.86285]
---

# BO_SW_25_UH_Estrategicas

Capa vectorial c_bo:25_UH_Estrategicas_ de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:25_UH_Estrategicas_`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.644931, -22.910435, -57.771573, -10.86285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_25_uh_estrategicas`).
[^metadata]: Metadatos de c_bo:25_UH_Estrategicas_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_25_uh_estrategicas/datapackage.json`).
